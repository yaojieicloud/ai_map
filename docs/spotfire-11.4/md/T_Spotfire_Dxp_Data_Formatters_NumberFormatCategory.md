# NumberFormatCategory Enumeration

| NumberFormatCategory Enumeration | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Defines the different number format categories supported by[NumberFormatter](T_Spotfire_Dxp_Data_Formatters_NumberFormatter.md).Namespace:[Spotfire.Dxp.Data.Formatters](N_Spotfire_Dxp_Data_Formatters.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Formatters Namespace](N_Spotfire_Dxp_Data_Formatters.md)