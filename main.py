import json

def main():
    with open('data/followers_1.json', 'r', encoding='utf-8') as file:
        followers = json.load(file)

    with open('data/following.json', 'r', encoding='utf-8') as f:
        following = json.load(f)

    followers_usernames = {entry["string_list_data"][0]["value"] for entry in followers}
    following_usernames = {entry["string_list_data"][0]["value"] for entry in following["relationships_following"]}

    not_following_back = sorted(following_usernames - followers_usernames)  
    followers_not_followed = sorted(followers_usernames - following_usernames) 

    
    stats = {
        "total_followers": len(followers_usernames),
        "total_following": len(following_usernames),
        "not_following_back_count": len(not_following_back),
        "followers_not_followed_count": len(followers_not_followed)
    }

    print(" Estadísticas:")
    print(f"- Seguidores: {stats['total_followers']}")
    print(f"- Siguiendo: {stats['total_following']}")
    print(f"- No te siguen de vuelta: {stats['not_following_back_count']}")
    print(f"- Te siguen y no sigues: {stats['followers_not_followed_count']}")
    print()

    print("Gente que sigues y no te sigue:")
    for user in not_following_back:
        print("-", user)

    print("\nGente que te sigue y no sigues:")
    for user in followers_not_followed:
        print("-", user)

    output = {
        "stats": stats,
        "not_following_back": not_following_back,
        "followers_not_followed": followers_not_followed
    }

    with open("output.json", "w", encoding="utf-8") as out_file:
        json.dump(output, out_file, indent=4, ensure_ascii=False)

    print("\nResultados guardados en 'output.json'")


if __name__ == "__main__":
    main()
