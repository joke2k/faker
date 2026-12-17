from typing import List

from .. import Provider as SsnProvider


class Provider(SsnProvider):
    ssn_formats = ("###.####.####.##",)

    def ssn(self) -> str:
        """
        Returns a 13 digits Swiss SSN named AHV (German) or
            AVS (French and Italian)
            See: http://www.bsv.admin.ch/themen/ahv/00011/02185/
        """

        def _checksum(digits):
            evensum = sum(digits[:-1:2])
            oddsum = sum(digits[1::2])
            return (10 - ((evensum + oddsum * 3) % 10)) % 10

        digits: List[int] = [7, 5, 6]
        # create an array of first 9 elements initialized randomly
        digits += self.generator.random.sample(range(10), 9)
        # determine the last digit to make it qualify the test
        digits.append(_checksum(digits))
        # repeat steps until it does qualify the test

        digits_ = "".join([str(d) for d in digits])
        return f"{digits_[:3]}.{digits_[3:7]}.{digits_[7:11]}.{digits_[11:]}"

    def vat_id(self) -> str:
        """
        :return: Swiss UID number

        The check digit is the modulo 11 check digit of the first eight
        digits with the weights 5, 4, 3, 2, 7, 6, 5, 4. A check digit of 11
        becomes 0, and numbers whose check digit would be 10 are never
        assigned, so another number is drawn.
        See: https://www.bfs.admin.ch/en/enterprise-identification
        """

        def _checksum(digits: str) -> int:
            weights = (5, 4, 3, 2, 7, 6, 5, 4)
            return 11 - (sum(int(digit) * weight for digit, weight in zip(digits, weights)) % 11)

        while True:
            vat_id: str = self.numerify("########")
            check_digit = _checksum(vat_id)
            if check_digit != 10:
                return "CHE" + vat_id + str(check_digit % 11)
