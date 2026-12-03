# NumberFormatterDecimalDigits Property

| NumberFormatterDecimalDigits Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the number of decimal digits.

            If not explicitly set, a default value is returned according to

            the current[Category](P_Spotfire_Dxp_Data_Formatters_NumberFormatter_Category.md):General: -1 (not applicable)Number:CultureInfo.NumberFormat.NumberDecimalDigitsCurrency:CultureInfo.NumberFormat.CurrencyDecimalDigitsPercentage:CultureInfo.NumberFormat.PercentDecimalDigitsScientific: 6Custom: -1 (not applicable)Namespace:[Spotfire.Dxp.Data.Formatters](N_Spotfire_Dxp_Data_Formatters.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[NumberFormatter Class](T_Spotfire_Dxp_Data_Formatters_NumberFormatter.md)[Spotfire.Dxp.Data.Formatters Namespace](N_Spotfire_Dxp_Data_Formatters.md)