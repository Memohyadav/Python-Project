import numpy as np
marks = np.array([35,30,55,89,96])

total_marks = np.sum(marks)
print("Total Marks : " , total_marks)

Average_marks = np.mean(marks)
print("Average Marks : ",Average_marks)

high_marks = np.max(marks)
print("A++ Grade : ", high_marks)

low_marks = np.min(marks)
print("D Grade : ", low_marks)

if np.all(marks >= 55):
    print("Passed !! Very Good $")

else:
    print("Fail Very Bad")

def cal_per():
    per = (np.sum(marks) /(len(marks) * 100)) * 100
    print("Percentage : ", per,"%")

cal_per()

passed =  np.sum(marks >= 50)
print("Passed ", passed)

failed =  np.sum(marks <= 50)
print("Failed ", failed)