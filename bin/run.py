import os

program1 = "PFPMingBase.exe"
program1 = "PFPMing.exe"
dataset = "BMS1.txt"

maxsize = 10000
rminsup = 0.02
maxPer = 250
tau = 0.9
step = maxsize/10
csize = int(0)

'''先生成不确定数据'''
'''生成10个不确定数据集，所以10次循环'''

while(csize < maxsize):
        '''长度'''
        csize = csize + int(step)
        minSup = int(csize*rminsup)
        '''加概率：需要确定数据集名、待裁剪的长度、输出的数据集名'''
        
        '''输入数据的相对路径和数据集名'''
        inputPath = ".\\原始数据集\\"
        inputDataset = dataset

        os.system("md " + ".\\scalability\\" + dataset[0:len(dataset)-4] + "\\" + str(csize))    

        '''输出数据的相对路径和数据集名'''
        outputPath = ".\\scalability\\"+dataset[0:len(dataset)-4]+"\\"+str(csize)+"\\"
        outputDataset = dataset[0:len(dataset)-4]+"_"+str(csize)+".txt"
        
        os.system("java -classpath .\\bin Uncertain " + inputPath + inputDataset + " " + outputPath + outputDataset + " " + str(csize))

        '''使服从正态分布'''
        gaussDataset = outputDataset[0:len(outputDataset)-4]+"_gauss.txt"
        os.system(".\\bin\\dataconvertor.exe " + outputPath+outputDataset + " " + outputPath+gaussDataset + " 0.5 0.5")

        print(csize)

        inputdata = outputPath+gaussDataset
        outputdata1 = outputPath+str(minSup)+"_"+str(maxPer)+"_"+str(tau)+".txt"
        os.system(".\\bin\\pfpmingbase.exe " + inputdata + " " + outputdata1 + " " + str(minSup) + " " + str(maxPer) + " " + str(tau) + " 0 0")
        outputdata2 = outputPath+str(minSup)+"_"+str(maxPer)+"_"+str(tau)+"_优化.txt"
        os.system(".\\bin\\pfpming.exe " + inputdata + " " + outputdata2 + " " + str(minSup) + " " + str(maxPer) + " " + str(tau) + " 0 0")
        outputdata3 = outputPath+str(minSup)+"_"+str(maxPer)+"_"+str(tau)+"_优化_切诺夫.txt"
        os.system(".\\bin\\pfpming.exe " + inputdata + " " + outputdata3 + " " + str(minSup) + " " + str(maxPer) + " " + str(tau) + " 1 0")


'''运行'''

