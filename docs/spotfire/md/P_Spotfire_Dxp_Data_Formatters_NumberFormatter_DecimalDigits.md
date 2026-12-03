# NumberFormatterDecimalDigits Property

| NumberFormatterDecimalDigits Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the number of decimal digits.

            If not explicitly set, a default value is returned according to

            the current[Category](P_Spotfire_Dxp_Data_Formatters_NumberFormatter_Category.md):General: -1 (not applicable)Number:CultureInfo.NumberFormat.NumberDecimalDigitsCurrency:CultureInfo.NumberFormat.CurrencyDecimalDigitsPercentage:CultureInfo.NumberFormat.PercentDecimalDigitsScientific: 6Custom: -1 (not applicable)Namespace:[Spotfire.Dxp.Data.Formatters](N_Spotfire_Dxp_Data_Formatters.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[NumberFormatter Class](T_Spotfire_Dxp_Data_Formatters_NumberFormatter.md)[Spotfire.Dxp.Data.Formatters Namespace](N_Spotfire_Dxp_Data_Formatters.md)