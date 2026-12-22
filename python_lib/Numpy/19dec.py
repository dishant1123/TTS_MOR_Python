import  numpy as np  
# load txt :  use  only when  data is  clean . 

"""stu_marks = np.loadtxt("python_lib/Numpy/student_marks (2).csv",
                    delimiter=",", 
                    dtype=int, 
                    skiprows=1)
print(stu_marks) 

# dispaly  only  maths  marks and  calculate the avg of maths marks . ---->
maths_marks = stu_marks[ :,1:2] 
print("avg of maths marks :",np.average(maths_marks))
"""
# genfrom txt :  use  when  data is  not  clean . 

"""
emp_data = np.genfromtxt("python_lib/Numpy/employee_salary.csv", 
                    delimiter=",", 
                    dtype=None, 
                    skip_header=1, 
                    filling_values="0")
print(emp_data)
print(emp_data[0])
"""