min_overall = 10e20
max_overall = 0
min_overall_country = ""
max_overall_country = ""
min_overall_year = 0
max_overall_year = 0

avg = 0
total_expect = 0
num_countires = 0
min_year = 10e20
max_year = 0
min_country = ""
max_country = ""

year = 0
country = ""

earliest_year = 10e20
earliest_year_country = ""

data_drop_year = 0
data_drop_country = ""
previous = 0

user = int(input("Enter the year of interest (1543-2019): "))
print()

with open("life-expectancy.csv") as data:
    next(data)
    for i in data:
        i = i.strip().split(",")
        print(i)

        country = i[0]
        year = int(i[2])
        life_expect = float(i[3])

        if life_expect < min_overall:
            min_overall = life_expect
            min_overall_country = country
            min_overall_year = year

        if life_expect > max_overall:
            max_overall = life_expect
            max_overall_country = country
            max_overall_year = year

        if year == user:
            total_expect += life_expect
            num_countires += 1
            avg = total_expect / num_countires

            if life_expect < min_year:
                min_year = life_expect
                min_country = country

            if life_expect > max_year:
                max_year = life_expect
                max_country = country

        if year < earliest_year:
            earliest_year = year
            earliest_year_country = country



print(f"The highest life expectancy is {max_overall} from {max_overall_country} in {max_overall_year}")
print(f"The lowest life expectancy is {min_overall} from {min_overall_country} in {min_overall_year}")
print(f"The earliest year we have data for is in: {earliest_year} in {earliest_year_country}\n")

print(f"The largest data drop between years was in 'year' in 'country'\n")

print(f"For the year {user}:")
print(f"The average life excpectancy across all countries was {avg:.2f}")
print(f"The max life expectancy was in {max_country} with {max_year}")
print(f"The min life expectancy was in {min_country} with {min_year}")

