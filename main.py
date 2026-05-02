class Arxitektor:
    def __init__(self, ismi, tajriba):
        self.ismi = ismi
        self.tajriba = tajriba

class Google:
    def __init__(self, arxitektor):
        self.arxitektor = arxitektor

class Meta:
    def __init__(self, arxitektor):
        self.arxitektor = arxitektor

class ArxitektorDasturchi(Arxitektor):
    def __init__(self, ismi, tajriba):
        super().__init__(ismi, tajriba)

    def google_tajriba(self):
        google = Google(self)
        return google

    def meta_tajriba(self):
        meta = Meta(self)
        return meta

arxitektor_dasturchi = ArxitektorDasturchi("Ismoil", 100)
google = arxitektor_dasturchi.google_tajriba()
meta = arxitektor_dasturchi.meta_tajriba()

print(arxitektor_dasturchi.ismi)
print(arxitektor_dasturchi.tajriba)
print(google.arxitektor.ismi)
print(google.arxitektor.tajriba)
print(meta.arxitektor.ismi)
print(meta.arxitektor.tajriba)
