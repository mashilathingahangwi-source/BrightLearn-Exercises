
import os

print (os.listdir("."))
import pandas as pd

df = spark.table("workspace.default.`1792006565741_expanded_patient_readmission_data")
print("hello")
#Display table....

df = spark.table("workspace.default.`1792006565741_expanded_patient_readmission_data`")
display(df.limit(5))
#check column name...........

print(df.columns)

#check Null...
df.select([df[c].isNull().alias(c)for c in df.columns]).display()
#group by readmission..

df.groupBy("Readmission").count().show()
#Stats

df.describe().show()

df.groupBy("Age").count().orderBy("Age").show()
df.printSchema()
#check duplicates....

print("Total rows:", df.count())
print("Disticnt rows:",df.distinct().count())
#checking if i can access my dataset... 

print("hello! my notebook is working")
print("is the dataset loaded?","df" in globals())
#checking missing values...

df.na.drop(). count()
df.summary().show()
#count missing values...
df.select([df[c].isNull().cast("int").alias(c) for c in df.columns]).groupBy().sum().show()
#category values
df.select("gender").distinct().show()
#check admission....
df.select("Admission Type").distinct().show()
#check the readimission...
df.groupBy("Readmission").count().show()
#check numerical columns....
df.describe().show()
#empty values....
from pyspark.sql.functions import col,trim
df.filter((trim(col("gender")) == "") | (trim(col("Admission Type")) == "")).count()
#preparing data for modelling...
df.columns
#numerical datafor outliers...
df.summary("min", "max", "mean").show()
#preparing for data visualisation...
display(df)
#count readmitted vs non readmitted patients...
df.groupBy("Readmission").count().show()
#create chart....
display(df.groupBy("Readmission").count())
#bar graph....
display(df.groupBy("Admission Type").count())
#patient count by gender....
display(df.groupBy("Gender").count())
%md

%md
