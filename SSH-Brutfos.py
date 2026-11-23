import argparse
from concurrent.futures import ThreadPoolExecutor

import requests

def req(wordlist,url):
            try:
                requ = requests.get(url+"/"+wordlist)
                # if requ.status_code == 200:
                # print(requ.status_code,wordlist)
                if requ.status_code == 200 :
                   
                    print(requ.status_code,"/",wordlist)
                   
            except requests.RequestException as e:
                print(e,"can't connect to"+url)
            

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("wordlist",help="wordlist")
    parser.add_argument("url",help="url")
    args = parser.parse_args()
    with open(args.wordlist) as word_list:
        words = [line.strip() for line in word_list if line.strip()]
    with ThreadPoolExecutor(max_workers=100) as executor:
        futures = [executor.submit(req, word, args.url) for word in words ]
        for future in futures:
            future.result()
    print("Done")