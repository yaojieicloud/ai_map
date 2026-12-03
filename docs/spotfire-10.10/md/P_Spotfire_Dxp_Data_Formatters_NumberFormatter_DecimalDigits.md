# NumberFormatterDecimalDigits Property

| NumberFormatterDecimalDigits Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets the number of decimal digits.

            If not explicitly set, a default value is returned according to

            the current[Category](P_Spotfire_Dxp_Data_Formatters_NumberFormatter_Category.md):General: -1 (not applicable)Number:CultureInfo.NumberFormat.NumberDecimalDigitsCurrency:CultureInfo.NumberFormat.CurrencyDecimalDigitsPercentage:CultureInfo.NumberFormat.PercentDecimalDigitsScientific: 6Custom: -1 (not applicable)Namespace:[Spotfire.Dxp.Data.Formatters](N_Spotfire_Dxp_Data_Formatters.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public int DecimalDigits { get; set; }
```

##### Property Value
Type:Int32
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | The property is being set and the formatter is read-only. |

## Remarks

---
This property does not have any effect on theGeneralandCustomcategories.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[NumberFormatter Class](T_Spotfire_Dxp_Data_Formatters_NumberFormatter.md)[Spotfire.Dxp.Data.Formatters Namespace](N_Spotfire_Dxp_Data_Formatters.md)