#Viết chương trình đọc tập tin input bao gồm N dòng, mỗi dòng là 1 số tự nhiên..Chương trình này sẽ đưa ra kết quả ở output gồm n dòng, mỗi dòng lần lượt là các số nguyên tố khác nhau

def prime_factors(n):
    factors = set()

    while n % 2 == 0:      # xử lí các số lẻ 2
        factors.add(2)
        n //= 2

    i = 3                  # xử lí số lẻ

    while i * i <= n:
        while n % i == 0:
            factors.add(i)
            n //= i

        i += 2             # còn lại là số nguyên tố

    if n > 1:
        factors.add(n)

    return sorted(factors)
# đọc file

input_file = "input.txt"
output_file = "output.txt"

with open(input_file, "r") as f:
    lines = f.readlines()

results = []

for line in lines:
    num = int(line.strip())

    factors = prime_factors(num)

    results.append(", ".join(map(str, factors)))

with open(output_file, "w") as f:
    for res in results:
        f.write(res + "\n")