import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from banner import Banner
from vulnCheck import Vuln
from parse_port import Port
with open("result.text", "w") as f:
        pass

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("target")
    parser.add_argument("-p", "--port", default="80",
                        help="e.g. 80 or 22,80,8000-8010")
    args = parser.parse_args()

    ports = Port.parse_ports(args.port)
    print(f"[*] scanning {args.target}")
    
    with ThreadPoolExecutor(max_workers=300) as executor:
        futures = {executor.submit(Banner.get_banner, args.target, p): p for p in ports}
        for future in as_completed(futures):
            p = futures[future]
            banner = future.result()
            print(banner)

            if banner:
                
                v=str(Vuln.vulnCheck(banner)).encode('utf-8')
                
                print(f"[+] tcp {p} open! banner: {banner}\n")
                with open("result.text", "a") as f:
                    f.write(f"[+] tcp {p} open! banner: {banner}\n")
            