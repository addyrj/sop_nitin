# from django.contrib.auth.backends import ModelBackend
# import requests

# class CheckSubscription(ModelBackend):
#     def authenticate(self, request, username=None, password=None, **kwargs):

#         # 🔹 1. API call FIRST
#         try:
#             response = requests.post(
#                 "http://127.0.0.1:8000/crm/api/auth/",
#                 json={"username": username},
#                 timeout=5
#             )
#             data = response.json()
#         except Exception:
#             return None  # API fail → block login (optional)


#         import pdb;pdb.set_trace()
#         # 🔴 2. अगर subscription failed → LOGIN BLOCK
#         if data.get("status") != "success":

#             import pdb;pdb.set_trace
#             from django.contrib import messages 
#             messages.error(request, data.get('message', 'Subscription inactive')) 
#             return None # Block login before credential check



#         # 🔹 3. subscription OK → check credentials
#         return super().authenticate(request, username=username, password=password)