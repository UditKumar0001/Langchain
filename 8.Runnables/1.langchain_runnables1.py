from abc import ABC, abstractmethod

class Runnable(ABC):

    @abstractmethod
    def invoke(input_data):
        pass 


import random 

class dupliLLM(Runnable):

    def __init__(self):
        print('LLM created')

    def invoke(self, prompt):
        response_list = [
            'Delhi is the capital of India',
            'IPL is a cricket league',
            'AI stands for Artificial Intelligence'
        ]
        
        return {'response': random.choice(response_list)}

class dupliPromptTemplate(Runnable):

    def __init__(self, template, input_variables):
        self.template = template
        self.input = input_variables

    def invoke(self, input_dict):
        return self.template.format(**input_dict)

class RunnableConnector(Runnable):
    def __init__(self, runnable_list):
        self.runnable_list = runnable_list

    def invoke(self,input_data):
        for runnable in self.runnable_list:
            input_data = runnable.invoke(input_data)

        return input_data

template = dupliPromptTemplate(
    template='write a {length} poem about {topic}',
    input_variables=['length', 'topic']
)

llm = dupliLLM()

chain = RunnableConnector([template, llm])

print(chain.invoke({'length':'long', 'topic':'India'}))
