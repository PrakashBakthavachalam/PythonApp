import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Create the dataset from the Election Commission data
data = {
    'S.No': range(1, 90),
    'Constituency': [
        'RAMNAGAR(2)', 'NARKATIAGANJ(3)', 'BAGAHA(4)', 'LAURIYA(5)', 'NAUTAN(6)',
        'BETTIAH(8)', 'RAXAUL(10)', 'HARSIDHI (13)', 'KALYANPUR(16)', 'PIPRA(17)',
        'MADHUBAN(18)', 'MOTIHARI(19)', 'CHIRAIA(20)', 'RIGA(23)', 'BATHNAHA(24)',
        'PARIHAR(25)', 'SITAMARHI(28)', 'BENIPATTI(32)', 'KHAJAULI(33)', 'RAJNAGAR(37)',
        'JHANJHARPUR(38)', 'CHHATAPUR(45)', 'NARPATGANJ(46)', 'SIKTI(51)', 'BANMANKHI(59)',
        'PURNIA(62)', 'KATIHAR(63)', 'PRANPUR(66)', 'KORHA(69)', 'GAURA BAURAM(79)',
        'ALINAGAR(81)', 'DARBHANGA(83)', 'HAYAGHAT(84)', 'KEOTI(86)', 'JALE(87)',
        'AURAI(89)', 'KURHANI(93)', 'MUZAFFARPUR(94)', 'BARURAJ(96)', 'SAHEBGANJ(98)',
        'BAIKUNTHPUR(99)', 'GOPALGANJ(101)', 'SIWAN(105)', 'DARAUNDA(109)', 'GORIAKOTHI(111)',
        'BANIAPUR(115)', 'TARAIYA(116)', 'CHAPRA(118)', 'AMNOUR(120)', 'SONEPUR(122)',
        'HAJIPUR(123)', 'LALGANJ(124)', 'PATEPUR(130)', 'MOHIUDDINNAGAR(137)', 'ROSERA(139)',
        'BACHHWARA(142)', 'TEGHRA(143)', 'BEGUSARAI(146)', 'BIHPUR(152)', 'PIRPAINTI(154)',
        'BHAGALPUR(156)', 'BANKA(161)', 'KATORIA(162)', 'TARAPUR(164)', 'MUNGER(165)',
        'LAKHISARAI(168)', 'BIHARSHARIF(172)', 'BARH(179)', 'DIGHA(181)', 'BANKIPUR(182)',
        'KUMHRAR(183)', 'PATNA SAHIB(184)', 'DANAPUR(186)', 'BIKRAM(191)', 'BARHARA(193)',
        'ARRAH(194)', 'AGIAON(195)', 'TARARI(196)', 'SHAHPUR(198)', 'BUXAR(200)',
        'MOHANIA(204)', 'BHABUA(205)', 'ARWAL(214)', 'AURANGABAD(223)', 'GURUA(225)',
        'GAYA TOWN(230)', 'WAZIRGANJ(234)', 'HISUA(236)', 'JAMUI(241)'
    ],
    'Winning_Candidate': [
        'NAND KISHOR RAM', 'SANJAY KUMAR PANDEY', 'RAM SINGH', 'VINAY BIHARI', 'NARAYAN PRASAD',
        'RENU DEVI', 'PRAMOD KUMAR SINHA', 'KRISHNANANDAN PASWAN', 'SACHINDRA PRASAD SINGH', 'SHYAM BABU PRASAD YADAV',
        'RANA RANDHIR', 'PRAMOD KUMAR', 'LAL BABU PRASAD GUPTA', 'BAIDYANATH PRASAD', 'ANIL KUMAR',
        'GAYETRI DEVI', 'SUNIL KUMAR PINTU', 'VINOD NARAYAN JHA', 'ARUN SHANKAR PRASAD', 'SUJEET KUMAR',
        'NITISH MISHRA', 'NIRAJ KUMAR SINGH', 'DEVANTI YADAV', 'VIJAY KUMAR MANDAL', 'KRISHNA KUMAR RISHI',
        'VIJAY KUMAR KHEMKA', 'TARKISHORE PRASAD', 'NISHA SINGH', 'KAVITA DEVI', 'SUJIT KUMAR',
        'MAITHILI THAKUR', 'SANJAY SARAOGI', 'RAM CHANDRA PRASAD', 'MURARI MOHAN JHA', 'JIBESH KUMAR',
        'RAMA NISHAD', 'KEDAR PD GUPTA', 'RANJAN KUMAR', 'ARUN KUMAR SINGH', 'RAJU KUMAR SINGH',
        'MITHILESH TIWARI', 'SUBHASH SINGH', 'MANGAL PANDEY', 'KARNJEET SINGH ALIAS VYAS SINGH', 'DEVESH KANT SINGH',
        'KEDAR NATH SINGH', 'JANAK SINGH', 'CHHOTI KUMARI', 'KRISHAN KUMAR MANTOO', 'VINAY KUMAR SINGH',
        'AWADHESH SINGH', 'SANJAY KUMAR SINGH', 'LAKHENDRA KUMAR RAUSHAN', 'RAJESH KUMAR SINGH', 'BIRENDRA KUMAR',
        'SURENDRA MEHTA', 'RAJNISH KUMAR', 'KUNDAN KUMAR', 'KUMAR SHAILENDRA', 'MURARI PASAVAN',
        'ROHIT PANDEY', 'RAM NARAYAN MANDAL', 'PURAN LAL TUDU', 'SAMRAT CHOUDHARY', 'KUMAR PRANAY',
        'VIJAY KUMAR SINHA', 'DR. SUNIL KUMAR', 'SIYARAM SINGH', 'SANJIV CHAURASIA', 'NITIN NABIN',
        'SANJAY KUMAR', 'RATNESH KUMAR', 'RAM KRIPAL YADAV', 'SIDDHARTH SAURAV', 'RAGHVENDRA PRATAP SINGH',
        'SANJAY SINGH (TIGER)', 'MAHESH PASWAN', 'VISHAL PRASHANT', 'RAKESH RANJAN', 'ANAND MISHRA',
        'SANGITA KUMARI', 'BHARAT BIND', 'MANOJ KUMAR', 'TRIVIKRAM NARAYAN SINGH', 'UPENDRA PRASAD',
        'PREM KUMAR', 'BIRENDRA SINGH', 'ANIL SINGH', 'SHREYASI SINGH'
    ],
    'Total_Votes': [
        115214, 100044, 106875, 96510, 101952, 91907, 106765, 96864, 89057, 110422,
        86002, 106080, 90572, 117393, 123698, 82644, 104226, 87153, 101151, 108362,
        107958, 122491, 120557, 111342, 122494, 127614, 100255, 108565, 123495, 77682,
        84915, 97453, 77222, 89123, 100496, 104085, 107811, 100477, 96879, 106322,
        104133, 96892, 92379, 87047, 105909, 95606, 85564, 86845, 75525, 90842,
        113221, 127650, 108356, 89208, 122773, 100343, 112770, 119506, 91458, 140608,
        100770, 95588, 94260, 122480, 108028, 122408, 109304, 99446, 111001, 98299,
        100485, 130366, 119877, 101189, 79593, 94201, 69412, 96887, 88655, 84901,
        76290, 80039, 79854, 87200, 99758, 90878, 94574, 95885, 123868
    ],
    'Margin': [
        35680, 26458, 6313, 26966, 22072, 22373, 17878, 7095, 15568, 10745,
        5492, 13563, 39360, 33125, 51769, 17189, 5562, 23932, 13126, 42185,
        54849, 16178, 25353, 19322, 45296, 33222, 22154, 7752, 22257, 5669,
        11730, 24593, 11839, 7305, 21862, 57206, 9718, 32657, 29052, 13522,
        16953, 28972, 9370, 18367, 12385, 15436, 1329, 7600, 3808, 4767,
        18509, 32167, 22380, 11682, 50533, 15841, 35364, 30632, 30025, 53107,
        13474, 23764, 10986, 45843, 18750, 24940, 29168, 24813, 59079, 51936,
        47524, 38900, 29133, 5601, 14403, 19581, 95, 11464, 15225, 28353,
        18752, 24415, 14093, 6794, 24194, 26423, 12733, 27849, 54498
    ]
}

df = pd.DataFrame(data)

# Calculate additional metrics
df['Vote_Share_Percent'] = (df['Margin'] / df['Total_Votes'] * 100).round(2)
df['Margin_Category'] = pd.cut(df['Margin'], 
                                bins=[0, 5000, 15000, 30000, float('inf')],
                                labels=['Very Close (<5k)', 'Close (5k-15k)', 'Comfortable (15k-30k)', 'Landslide (>30k)'])

# Display basic statistics
print("=" * 80)
print("BIHAR BJP ELECTION RESULTS - COMPREHENSIVE ANALYSIS")
print("=" * 80)
print(f"\nTotal Seats Won by BJP: {len(df)}")
print(f"Total Votes Received: {df['Total_Votes'].sum():,}")
print(f"Average Votes per Constituency: {df['Total_Votes'].mean():,.0f}")
print(f"Average Victory Margin: {df['Margin'].mean():,.0f}")

print("\n" + "=" * 80)
print("TOP 10 CONSTITUENCIES BY VOTE COUNT")
print("=" * 80)
print(df.nlargest(10, 'Total_Votes')[['Constituency', 'Winning_Candidate', 'Total_Votes', 'Margin']])

print("\n" + "=" * 80)
print("TOP 10 CONSTITUENCIES BY VICTORY MARGIN")
print("=" * 80)
print(df.nlargest(10, 'Margin')[['Constituency', 'Winning_Candidate', 'Total_Votes', 'Margin']])

print("\n" + "=" * 80)
print("TOP 10 CLOSEST CONTESTS")
print("=" * 80)
print(df.nsmallest(10, 'Margin')[['Constituency', 'Winning_Candidate', 'Total_Votes', 'Margin']])

print("\n" + "=" * 80)
print("VICTORY MARGIN DISTRIBUTION")
print("=" * 80)
print(df['Margin_Category'].value_counts().sort_index())

print("\n" + "=" * 80)
print("STATISTICAL SUMMARY")
print("=" * 80)
print(df[['Total_Votes', 'Margin']].describe())

# Create visualizations
fig, axes = plt.subplots(2, 2, figsize=(16, 12))
fig.suptitle('Bihar BJP Election Results Analysis - November 2025', fontsize=16, fontweight='bold')

# 1. Distribution of Total Votes
axes[0, 0].hist(df['Total_Votes'], bins=30, color='#FF9933', edgecolor='black', alpha=0.7)
axes[0, 0].axvline(df['Total_Votes'].mean(), color='red', linestyle='--', linewidth=2, label=f'Mean: {df["Total_Votes"].mean():,.0f}')
axes[0, 0].set_xlabel('Total Votes', fontsize=11)
axes[0, 0].set_ylabel('Number of Constituencies', fontsize=11)
axes[0, 0].set_title('Distribution of Total Votes Across Constituencies', fontsize=12, fontweight='bold')
axes[0, 0].legend()
axes[0, 0].grid(True, alpha=0.3)

# 2. Distribution of Victory Margins
axes[0, 1].hist(df['Margin'], bins=30, color='#138808', edgecolor='black', alpha=0.7)
axes[0, 1].axvline(df['Margin'].mean(), color='red', linestyle='--', linewidth=2, label=f'Mean: {df["Margin"].mean():,.0f}')
axes[0, 1].set_xlabel('Victory Margin', fontsize=11)
axes[0, 1].set_ylabel('Number of Constituencies', fontsize=11)
axes[0, 1].set_title('Distribution of Victory Margins', fontsize=12, fontweight='bold')
axes[0, 1].legend()
axes[0, 1].grid(True, alpha=0.3)

# 3. Top 15 Constituencies by Margin
top_15_margin = df.nlargest(15, 'Margin')
axes[1, 0].barh(range(len(top_15_margin)), top_15_margin['Margin'], color='#FF9933', edgecolor='black')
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
axes2[0].scatter(df['Total_Votes'], df['Margin'], alpha=0.6, s=100, color='#FF9933', edgecolor='black')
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

print("\n" + "=" * 80)
print("ANALYSIS COMPLETE - Visualizations displayed")
print("=" * 80)