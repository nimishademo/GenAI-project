#from langchain_community.tools import DuckDuckGoSearchRun
# search_tool =DuckDuckGoSearchRun()
# results = search_tool.invoke("ipl_news")
# print(results)

####shell tool
from langchain_community.tools.shell import ShellTool
shell_tool =ShellTool()
result = shell_tool.invoke("whoami")
print(result)