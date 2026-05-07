def tekis_listga_aylantir(nested_list):
    for element in nested_list:
        if isinstance(element, list):
            yield from tekis_listga_aylantir(element)
        else:
            yield element

def asosiy_funktsiya():
    nested_list = [1, [2, [3, 4]], 5, [6, [7, [8, 9]]]]
    tekis_list = list(tekis_listga_aylantir(nested_list))
    print("Asl ro'yxat:", nested_list)
    print("Tekis ro'yxat:", tekis_list)

def qayta_ishtirish():
    nested_list2 = [[1, 2], [3, [4, 5]], [6, [7, 8]]]
    tekis_list2 = list(tekis_listga_aylantir(nested_list2))
    print("Asl ro'yxat 2:", nested_list2)
    print("Tekis ro'yxat 2:", tekis_list2)

def boshqa_misol():
    nested_list3 = [1, [2, [3, [4, [5, 6]]]]]
    tekis_list3 = list(tekis_listga_aylantir(nested_list3))
    print("Asl ro'yxat 3:", nested_list3)
    print("Tekis ro'yxat 3:", tekis_list3)

def murakkab_misol():
    nested_list4 = [[1, 2], [3, [4, 5]], [6, [7, [8, [9, 10]]]]]
    tekis_list4 = list(tekis_listga_aylantir(nested_list4))
    print("Asl ro'yxat 4:", nested_list4)
    print("Tekis ro'yxat 4:", tekis_list4)

asosiy_funktsiya()
qayta_ishtirish()
boshqa_misol()
murakkab_misol()