from langchain_community.document_loaders import csv_loader

loader = csv_loader(file_path='social_network.csv')

data =loader.load()

print(data)