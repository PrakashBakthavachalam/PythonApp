import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import requests
from bs4 import BeautifulSoup
import tkinter as tk
from tkinter import messagebox, simpledialog
import re

def fetch_election_data(url):
    """Fetch and parse election data from the provided URL (supports both JSON and HTML)"""
    try:
        print("Fetching data from URL...")
        
        # Add headers to mimic a browser request
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'application/json,text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
        }
        
        response = requests.get(url, headers=headers, timeout=15)
        response.raise_for_status()
        
        # Check if the response is JSON
        if url.endswith('.json') or 'application/json' in response.headers.get('Content-Type', ''):
            print("Parsing JSON data...")
            json_data = response.json()
            
            # Extract data from JSON structure
            data = {
                'S.No': [],
                'Constituency': [],
                'Winning_Candidate': [],
                'Total_Votes': [],
                'Margin': [],
                'Status': []
            }
            
            # Determine JSON structure and extract data
            if isinstance(json_data, dict):
                # Try to find party data
                party_name = "Unknown Party"
                
                # Look for party information in various possible keys
                for key in ['partyName', 'party_name', 'party', 'Party']:
                    if key in json_data:
                        party_name = json_data[key]
                        break
                
                # Extract constituencies data
                constituencies = []
                for key in ['constituencies', 'results', 'data', 'Constituencywise']:
                    if key in json_data:
                        constituencies = json_data[key]
                        break
                
                if not constituencies and 'statewise' in json_data:
                    # Handle nested structure
                    for state_data in json_data.get('statewise', []):
                        if isinstance(state_data, dict) and 'constituencies' in state_data:
                            constituencies = state_data['constituencies']
                            break
                
                # Parse constituencies
                for idx, const in enumerate(constituencies, 1):
                    if isinstance(const, dict):
                        data['S.No'].append(str(idx))
                        data['Constituency'].append(const.get('constituency', const.get('name', 'Unknown')))
                        data['Winning_Candidate'].append(const.get('candidate', const.get('winner', 'Unknown')))
                        data['Total_Votes'].append(int(const.get('votes', const.get('total_votes', 0))))
                        data['Margin'].append(int(const.get('margin', 0)))
                        data['Status'].append(const.get('status', ''))
            
            elif isinstance(json_data, list):
                party_name = "Party"
                for idx, const in enumerate(json_data, 1):
                    if isinstance(const, dict):
                        data['S.No'].append(str(idx))
                        data['Constituency'].append(const.get('constituency', const.get('name', 'Unknown')))
                        data['Winning_Candidate'].append(const.get('candidate', const.get('winner', 'Unknown')))
                        data['Total_Votes'].append(int(const.get('votes', const.get('total_votes', 0))))
                        data['Margin'].append(int(const.get('margin', 0)))
                        data['Status'].append(const.get('status', ''))
            
            if not data['S.No']:
                raise Exception("Could not parse JSON structure. Please check the JSON format.")
            
            print(f"Successfully extracted data for {len(data['S.No'])} constituencies from JSON")
            return data, party_name
        
        else:
            # Parse HTML
            print("Parsing HTML data...")
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Find the table with election results
            table = soup.find('table')
            if not table:
                raise Exception("No table found on the page")
            
            # Extract data from table
            data = {
                'S.No': [],
                'Constituency': [],
                'Winning_Candidate': [],
                'Total_Votes': [],
                'Margin': [],
                'Status': []
            }
            
            rows = table.find_all('tr')[1:]  # Skip header row
            
            for row in rows:
                cols = row.find_all('td')
                if len(cols) >= 5:
                    data['S.No'].append(cols[0].text.strip())
                    data['Constituency'].append(cols[1].text.strip())
                    data['Winning_Candidate'].append(cols[2].text.strip())
                    data['Total_Votes'].append(int(cols[3].text.strip().replace(',', '')))
                    data['Margin'].append(int(cols[4].text.strip().replace(',', '')))
                    data['Status'].append(cols[5].text.strip() if len(cols) > 5 else '')
            
            # Extract party name from page
            party_heading = soup.find('h2')
            party_name = party_heading.text.strip() if party_heading else "Party"
            
            print(f"Successfully extracted data for {len(data['S.No'])} constituencies from HTML")
            return data, party_name
        
    except requests.exceptions.RequestException as e:
        raise Exception(f"Error fetching URL: {str(e)}")
    except Exception as e:
        raise Exception(f"Error parsing data: {str(e)}")

def analyze_election_data(df, party_name):
    """Perform comprehensive analysis on election data"""
    
    # Calculate additional metrics
    df['Vote_Share_Percent'] = (df['Margin'] / df['Total_Votes'] * 100).round(2)
    df['Margin_Category'] = pd.cut(df['Margin'], 
                                    bins=[0, 5000, 15000, 30000, float('inf')],
                                    labels=['Very Close (<5k)', 'Close (5k-15k)', 
                                           'Comfortable (15k-30k)', 'Landslide (>30k)'])
    
    # Display basic statistics
    print("\n" + "=" * 80)
    print(f"{party_name.upper()} - ELECTION RESULTS ANALYSIS")
    print("=" * 80)
    print(f"\nTotal Seats Won: {len(df)}")
    print(f"Total Votes Received: {df['Total_Votes'].sum():,}")
    print(f"Average Votes per Constituency: {df['Total_Votes'].mean():,.0f}")
    print(f"Average Victory Margin: {df['Margin'].mean():,.0f}")
    print(f"Median Victory Margin: {df['Margin'].median():,.0f}")
    
    print("\n" + "=" * 80)
    print("TOP 10 CONSTITUENCIES BY VOTE COUNT")
    print("=" * 80)
    print(df.nlargest(10, 'Total_Votes')[['Constituency', 'Winning_Candidate', 
                                           'Total_Votes', 'Margin']].to_string(index=False))
    
    print("\n" + "=" * 80)
    print("TOP 10 CONSTITUENCIES BY VICTORY MARGIN")
    print("=" * 80)
    print(df.nlargest(10, 'Margin')[['Constituency', 'Winning_Candidate', 
                                     'Total_Votes', 'Margin']].to_string(index=False))
    
    print("\n" + "=" * 80)
    print("TOP 10 CLOSEST CONTESTS")
    print("=" * 80)
    print(df.nsmallest(10, 'Margin')[['Constituency', 'Winning_Candidate', 
                                      'Total_Votes', 'Margin']].to_string(index=False))
    
    print("\n" + "=" * 80)
    print("VICTORY MARGIN DISTRIBUTION")
    print("=" * 80)
    print(df['Margin_Category'].value_counts().sort_index().to_string())
    
    print("\n" + "=" * 80)
    print("STATISTICAL SUMMARY")
    print("=" * 80)
    print(df[['Total_Votes', 'Margin']].describe().to_string())
    
    return df

def create_visualizations(df, party_name):
    """Create comprehensive visualizations"""
    
    # Create main analysis plots
    fig, axes = plt.subplots(2, 2, figsize=(16, 12))
    fig.suptitle(f'{party_name} - Election Results Analysis', fontsize=16, fontweight='bold')
    
    # 1. Distribution of Total Votes
    axes[0, 0].hist(df['Total_Votes'], bins=30, color='#FF9933', edgecolor='black', alpha=0.7)
    axes[0, 0].axvline(df['Total_Votes'].mean(), color='red', linestyle='--', 
                       linewidth=2, label=f'Mean: {df["Total_Votes"].mean():,.0f}')
    axes[0, 0].set_xlabel('Total Votes', fontsize=11)
    axes[0, 0].set_ylabel('Number of Constituencies', fontsize=11)
    axes[0, 0].set_title('Distribution of Total Votes', fontsize=12, fontweight='bold')
    axes[0, 0].legend()
    axes[0, 0].grid(True, alpha=0.3)
    
    # 2. Distribution of Victory Margins
    axes[0, 1].hist(df['Margin'], bins=30, color='#138808', edgecolor='black', alpha=0.7)
    axes[0, 1].axvline(df['Margin'].mean(), color='red', linestyle='--', 
                       linewidth=2, label=f'Mean: {df["Margin"].mean():,.0f}')
    axes[0, 1].set_xlabel('Victory Margin', fontsize=11)
    axes[0, 1].set_ylabel('Number of Constituencies', fontsize=11)
    axes[0, 1].set_title('Distribution of Victory Margins', fontsize=12, fontweight='bold')
    axes[0, 1].legend()
    axes[0, 1].grid(True, alpha=0.3)
    
    # 3. Top 15 Constituencies by Margin
    top_15_margin = df.nlargest(15, 'Margin')
    axes[1, 0].barh(range(len(top_15_margin)), top_15_margin['Margin'], 
                    color='#FF9933', edgecolor='black')
    axes[1, 0].set_yticks(range(len(top_15_margin)))
    axes[1, 0].set_yticklabels(top_15_margin['Constituency'], fontsize=9)
    axes[1, 0].set_xlabel('Victory Margin', fontsize=11)
    axes[1, 0].set_title('Top 15 Constituencies by Victory Margin', fontsize=12, fontweight='bold')
    axes[1, 0].invert_yaxis()
    axes[1, 0].grid(True, alpha=0.3, axis='x')
    
    # 4. Margin Category Distribution
    margin_counts = df['Margin_Category'].value_counts()
    colors = ['#FF6B6B', '#FFA500', '#4CAF50', '#2196F3']
    axes[1, 1].pie(margin_counts.values, labels=margin_counts.index, autopct='%1.1f%%', 
                   colors=colors, startangle=90, textprops={'fontsize': 10})
    axes[1, 1].set_title('Victory Margin Categories', fontsize=12, fontweight='bold')
    
    plt.tight_layout()
    plt.show()
    
    # Create additional analysis plot
    fig2, axes2 = plt.subplots(1, 2, figsize=(16, 6))
    fig2.suptitle('Vote Share and Margin Analysis', fontsize=16, fontweight='bold')
    
    # Scatter plot: Total Votes vs Margin
    axes2[0].scatter(df['Total_Votes'], df['Margin'], alpha=0.6, s=100, 
                     color='#FF9933', edgecolor='black')
    axes2[0].set_xlabel('Total Votes', fontsize=11)
    axes2[0].set_ylabel('Victory Margin', fontsize=11)
    axes2[0].set_title('Total Votes vs Victory Margin', fontsize=12, fontweight='bold')
    axes2[0].grid(True, alpha=0.3)
    
    # Add correlation coefficient
    correlation = df['Total_Votes'].corr(df['Margin'])
    axes2[0].text(0.05, 0.95, f'Correlation: {correlation:.3f}', 
                  transform=axes2[0].transAxes, fontsize=11, verticalalignment='top',
                  bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
    
    # Box plot for margin distribution
    axes2[1].boxplot([df['Margin']], labels=['Victory Margin'], vert=True, patch_artist=True,
                     boxprops=dict(facecolor='#138808', alpha=0.7),
                     medianprops=dict(color='red', linewidth=2),
                     whiskerprops=dict(color='black'),
                     capprops=dict(color='black'))
    axes2[1].set_ylabel('Victory Margin', fontsize=11)
    axes2[1].set_title('Victory Margin Distribution (Box Plot)', fontsize=12, fontweight='bold')
    axes2[1].grid(True, alpha=0.3, axis='y')
    
    plt.tight_layout()
    plt.show()

def main():
    """Main function to run the election analysis"""
    
    # Create a simple tkinter window for URL input
    root = tk.Tk()
    root.withdraw()  # Hide the main window
    
    # Show input dialog for URL
    url = simpledialog.askstring(
        "Election Results Analysis",
        "Enter the Election Commission URL:\n\n(Example: https://results.eci.gov.in/ResultAcGenNov2025/partywisewinresult-369S04.htm)",
        parent=root
    )
    
    if not url:
        messagebox.showinfo("Cancelled", "No URL provided. Exiting.")
        return
    
    try:
        # Fetch data from URL
        data, party_name = fetch_election_data(url)
        
        # Create DataFrame
        df = pd.DataFrame(data)
        
        # Analyze data
        df = analyze_election_data(df, party_name)
        
        # Create visualizations
        create_visualizations(df, party_name)
        
        print("\n" + "=" * 80)
        print("ANALYSIS COMPLETE - All visualizations displayed")
        print("=" * 80)
        
        messagebox.showinfo("Success", f"Analysis completed successfully!\n\nTotal constituencies analyzed: {len(df)}")
        
    except Exception as e:
        messagebox.showerror("Error", f"An error occurred:\n\n{str(e)}")
        print(f"\nError: {str(e)}")

if __name__ == "__main__":
    main()