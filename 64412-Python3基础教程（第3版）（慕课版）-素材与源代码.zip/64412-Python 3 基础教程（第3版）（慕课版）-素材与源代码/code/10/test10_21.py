# test10_21.py：模块中的类
class test:
    data1 = 100

    def set(self, a):
        self.data2 = a

    def show(self):
        print('data1=%s data2=%s' % (self.data1, self.data2))


if __name__ == '__main__':
    print('模块独立运行的自测试输出：')
    x = test()
    x.set([1, 2, 3, 4])
    x.show()
