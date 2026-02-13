import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df=pd.read_csv("data.csv")

# data cleaning
df.columns=df.columns.str.strip().str.lower().str.replace(" ","_")
df=df.drop_duplicates()

# numeric columns cleaning
df["price"]=df["price"].astype(str).str.replace(",","").astype(int)
df["area"]=df["area"].astype(str).str.replace(",","").astype(int)
df["rate_per_sqft"]=df["rate_per_sqft"].astype(str).str.replace(",","").astype(int)

# categorical columns cleaning
df["status"]=df["status"].str.strip().str.lower()
df["rera_approval"]=df["rera_approval"].str.strip().str.lower().map({"approved by rera":True,"not approved by rera":False})
df["flat_type"]=df["flat_type"].str.strip().str.lower()
df["society"]=df["society"].str.strip().str.lower().str.replace("camelliaass","cameliaas", case=False)
df["company_name"]=df["company_name"].str.strip().str.lower().str.replace("camelliaass","cameliaas", case=False)

df=df.drop_duplicates()


# Question 1: Which is the costliest flat in the dataset?

costliest_flat=df.loc[df["price"].idxmax()]
print(f"The costliest flat is a {costliest_flat["bhk_count"]} BHK flat located in {costliest_flat["locality"]} priced at {costliest_flat["price"]/10000000} crores in {costliest_flat["society"]} society.")
print("--------------------------------------------------")
print(f"Costliest Flat Details:\n{costliest_flat}")


# Question 2: Which locality has the highest average price?

highest_avg_price_locality=df.groupby("locality")["price"].mean().idxmax()
print("\n")
print(f"The locality with the highest average price is {highest_avg_price_locality}.")
print("\n")


# Question 3: Which locality has the highest rate per square foot?

highest_rate_per_sqft_locality=df.groupby("locality")["rate_per_sqft"].mean().idxmax()
print("\n")
print(f"The locality with the highest rate per square foot is {highest_rate_per_sqft_locality}.")
print("\n")


# Question 4: Do ready-to-move properties cost more than under-construction properties?

ready_to_move_avg_price=df[df["status"]=="ready to move"]["price"].mean()
under_construction_avg_price=df[df["status"]=="under construction"]["price"].mean()

if ready_to_move_avg_price > under_construction_avg_price:
    print(f"\nOn average, ready-to-move properties are more expensive ({ready_to_move_avg_price/10000000:.2f} crores) than under-construction properties ({under_construction_avg_price/10000000:.2f} crores).\n")
else:
    print(f"\nOn average, under-construction properties are more expensive ({under_construction_avg_price/10000000:.2f} crores) than ready-to-move properties ({ready_to_move_avg_price/10000000:.2f} crores).\n")


# Question 5: Do RERA-approved properties command a price premium?

rera_approved_avg_price=df[df["rera_approval"]==True]["price"].mean()
rera_not_approved_avg_price=df[df["rera_approval"]==False]["price"].mean()

if rera_approved_avg_price > rera_not_approved_avg_price:
    print(f"\nOn average, RERA-approved properties are more expensive ({rera_approved_avg_price/10000000:.2f} crores) than non-RERA-approved properties ({rera_not_approved_avg_price/10000000:.2f} crores).\n")
else:
    print(f"\nOn average, non-RERA-approved properties are more expensive ({rera_not_approved_avg_price/10000000:.2f} crores) than RERA-approved properties ({rera_approved_avg_price/10000000:.2f} crores).\n")


# Question 6: How does area (sqft) impact property price?

sns.scatterplot(data=df, x="area", y="price")
plt.title("Area vs Price")
plt.xlabel("Area (sqft)")
plt.ylabel("Price (INR)")
plt.show()


# Question 7: Which BHK configuration is the most expensive on average?

most_expensive_bhk=df.groupby("bhk_count")["rate_per_sqft"].mean().idxmax()
print(f"\nThe most expensive BHK configuration on average is {most_expensive_bhk} BHK.\n")


# Question 8: Which property type (Apartment, Floor, Plot) is the costliest?

costliest_property_type=df.groupby("flat_type")["rate_per_sqft"].mean().idxmax()
print(f"\nThe costliest property type on average is {costliest_property_type}.\n")


# Question 9: Do certain builders or companies consistently price higher?

print("the top 5 builders that price higher are:")
top_5_builders=df.groupby("company_name")["rate_per_sqft"].mean().sort_values(ascending=False).head(5)
for builder in top_5_builders.index:
    print(builder)   


# Question 10: Are larger homes always more expensive per square foot?

sns.scatterplot(data=df, x="area", y="rate_per_sqft")
plt.title("Area vs Rate per Square Foot")
plt.xlabel("Area (sqft)")
plt.ylabel("Rate per Square Foot (INR)")
plt.show() # Answer: No 
