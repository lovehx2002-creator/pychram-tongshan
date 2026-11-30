# def make_food(*food):
#     """打印所有食物"""
#     print(food)
#
# make_food('hanbao', 'zhaji', 'fanqiejiang')
# make_food('hanbao')

def make_food(teast, size, *foods):
    """

    :param teast:
    :param size:
    :param foods:
    :return:
    """
    print(f"制作一个{teast}和{size}口味的汉堡，配料如下：")

    for food in foods:
        print(f"food - {food}")

make_food('spicy', '12','yang', 'qingcai', 'eggs')