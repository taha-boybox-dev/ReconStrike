class Vuln():
    def vulnCheck(ban):
        list_of_exploit=["SSH-2.0-OpenSSH_10.3p1 Debian-5","SSH-1.0-OpenSSH_10.3p1 Debian-5"]
        list_of_cve=["CVE-2023-38408","CVE-2023-38408"]
        i=0
        while 1 :
            try:
                if ban == list_of_exploit[i] :

                    true = list_of_cve[i]
                    print(true)


            except Exception :
                    break
            i = i+1