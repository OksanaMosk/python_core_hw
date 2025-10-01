import json

class Data:
    def __init__(self, file):
        self.__file = file
        self.__data= []
        self.__read_data()
        self.__show_data()


    def __read_data(self):
        with open(self.__file, 'r') as file:
            try:
                self.__data = json.loads(file.read())
            except Exception as e:
                print(e)

    def __show_data(self):
        res=[]
        l_arr=self.__data
        index=[0]*len(l_arr)

        while True:
            for i in range(len(l_arr)):
                while index[i] <= len(l_arr[i])-1:
                    new_id=l_arr[i][index[i]]['id']
                    index[i]+=1
                    if new_id not in res:
                        res.append(new_id)

                        break
            # з пятого разу🤬!!!!!!!!!!
            if all(index[i]==len(l_arr[i]) for i in range(len(l_arr))):
                break

        print(f'res={res}')

data = Data('list_4_3.json')

# python task4_3.py
