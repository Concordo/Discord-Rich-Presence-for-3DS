from nintendoclients.3ds import friends
from nintendoclients.common import authentication
import os
path = os.getcwd()
def Nintendorecup:
  auth_info = authentication.AuthenticationInfo()
  auth_info.set_pnid("PRETENDO_ID", "PRETENDO_PSW")
  client = friends.FriendsClient(auth_info)
  client.set_environment(friends.Environment.PRETENDO)
  presence = friend.presence

  if presence.is_online:
    join_availability = presence.game_key.unique_id
    print(f"Online on : {title_id}")
    if os.path.exists(f"{path}/db/3ds/base/{title_id}")
  else:
      print("Offline")
    
