import ThucHienPhepToan
import argparse

parser = argparse.ArgumentParser(description="Dành cho ai không muốn nhập vào số")
parser.add_argument("--so1", type=int, default=1, help = "Gia tri thu nhat")
parser.add_argument("--so2", type=int, default=2, help = "Gia tri thu hai")
parser.add_argument("--baud", type=int, default=9600)

args = parser.parse_args()
print('Tong hai so la:', ThucHienPhepToan.cong(args.so1, args.so2))