# NumberFormatCategory Enumeration

| NumberFormatCategory Enumeration | Spotfire 15.1 API Reference |
| --- | --- |
Defines the different number format categories supported by[NumberFormatter](T_Spotfire_Dxp_Data_Formatters_NumberFormatter.md).Namespace:[Spotfire.Dxp.Data.Formatters](N_Spotfire_Dxp_Data_Formatters.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[PersistenceVersionAttribute(2, 0)] public enum NumberFormatCategory
```

## Members

---

|   | Member name | Value | Description |
| --- | --- | --- | --- |
|   | General | 0 | A general and non-configurable format, with variable number of decimals and no group separator. The number is converted to the most compact of either fixed-point or scientific notation. |
|   | Number | 1 | A Configurable number format, which may be configured using[DecimalDigits](P_Spotfire_Dxp_Data_Formatters_NumberFormatter_DecimalDigits.md),[NegativePattern](P_Spotfire_Dxp_Data_Formatters_NumberFormatter_NegativePattern.md)and[GroupSeparatorEnabled](P_Spotfire_Dxp_Data_Formatters_NumberFormatter_GroupSeparatorEnabled.md). |
|   | Currency | 2 | A currency number format, which may be configured using[CurrencyCulture](P_Spotfire_Dxp_Data_Formatters_NumberFormatter_CurrencyCulture.md),[DecimalDigits](P_Spotfire_Dxp_Data_Formatters_NumberFormatter_DecimalDigits.md),[NegativePattern](P_Spotfire_Dxp_Data_Formatters_NumberFormatter_NegativePattern.md)and[GroupSeparatorEnabled](P_Spotfire_Dxp_Data_Formatters_NumberFormatter_GroupSeparatorEnabled.md). |
|   | Percentage | 3 | A percentage number format. which may be configured using[DecimalDigits](P_Spotfire_Dxp_Data_Formatters_NumberFormatter_DecimalDigits.md),[NegativePattern](P_Spotfire_Dxp_Data_Formatters_NumberFormatter_NegativePattern.md)and[GroupSeparatorEnabled](P_Spotfire_Dxp_Data_Formatters_NumberFormatter_GroupSeparatorEnabled.md). |
|   | Scientific | 4 | A scientific number format, which may be configured using[DecimalDigits](P_Spotfire_Dxp_Data_Formatters_NumberFormatter_DecimalDigits.md). |
|   | Custom | 5 | A custom number format. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Formatters Namespace](N_Spotfire_Dxp_Data_Formatters.md)