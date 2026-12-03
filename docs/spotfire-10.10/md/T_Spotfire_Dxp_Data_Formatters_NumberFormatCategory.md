# NumberFormatCategory Enumeration

| NumberFormatCategory Enumeration | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Defines the different number format categories supported by[NumberFormatter](T_Spotfire_Dxp_Data_Formatters_NumberFormatter.md).Namespace:[Spotfire.Dxp.Data.Formatters](N_Spotfire_Dxp_Data_Formatters.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Formatters Namespace](N_Spotfire_Dxp_Data_Formatters.md)