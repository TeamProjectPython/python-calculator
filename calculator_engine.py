import math


class CalculatorEngine:
    """Hesap makinesinin matematiksel işlemlerini ve geçmişini yöneten motor."""

    def __init__(self):
        self.history = []
        self._setup_safe_environment()

    def _setup_safe_environment(self):
        """eval() için güvenli matematik ortamı tanımlar."""
        self.safe_dict = {
            "sqrt": math.sqrt,
            "sin": lambda x: math.sin(math.radians(x)),
            "cos": lambda x: math.cos(math.radians(x)),
            "tan": lambda x: math.tan(math.radians(x)),
            "log": math.log10,
            "ln": math.log,
            "pi": math.pi,
            "e": math.e,
            "abs": abs,
            "factorial": math.factorial,
        }

    def evaluate(self, expression: str) -> str:
        """Verilen matematiksel ifadeyi güvenli bir şekilde hesaplar."""
        if not expression.strip():
            return ""

        # Arayüzdeki sembolleri Python sentaksına çevir
        parsed_expr = expression.replace("×", "*").replace("÷", "/")
        parsed_expr = parsed_expr.replace("^", "**").replace("%", "/100")

        try:
            result = eval(parsed_expr, {"__builtins__": None}, self.safe_dict)

            # Float tam sayı ise .0 kısmını temizle (ör. 8.0 -> 8)
            if isinstance(result, float) and result.is_integer():
                result = int(result)

            # Başarılı işlemi geçmişe ekle
            formatted_result = str(result)
            self.history.append(f"{expression} = {formatted_result}")
            return formatted_result

        except ZeroDivisionError:
            raise ValueError("Sıfıra bölme hatası!")
        except Exception:
            raise ValueError("Geçersiz İfade!")

    def get_history(self) -> list:
        """Geçmiş işlem listesini döner."""
        return self.history

    def clear_history(self):
        """Geçmiş kaydını temizler."""
        self.history.clear()