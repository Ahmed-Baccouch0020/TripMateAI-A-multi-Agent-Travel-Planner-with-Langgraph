from Tools.tavily_tool import  tavily_serach
from Tools.flight_to import search_flights
from backend import run_travel_agent
#res=tavily_serach("Best hotesls in Tunisie")
#print (search_flights("Plan a 7 days Japan trip from Bangladesh"))
user_input=input('Enter travel request:')
res=run_travel_agent(user_input=user_input,thread_id="test_user")

print(res)