# NumberFormatNegativePattern Enumeration

| NumberFormatNegativePattern Enumeration | Spotfire 15.1 API Reference |
| --- | --- |
Defines how negative values are formatted.Namespace:[Spotfire.Dxp.Data.Formatters](N_Spotfire_Dxp_Data_Formatters.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[PersistenceVersionAttribute(2, 0)] public enum NumberFormatNegativePattern
```

## Members

---

|   | Member name | Value | Description |
| --- | --- | --- | --- |
|   | NegativeSign | 0 | Use negative sign from[CultureInfo](P_Spotfire_Dxp_Data_Formatters_DataFormatterBase_CultureInfo.md). |
|   | Parentheses | 1 | Use parenthesis with the pattern:(n), wherenis the positive number format in[CultureInfo](P_Spotfire_Dxp_Data_Formatters_DataFormatterBase_CultureInfo.md). |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Formatters Namespace](N_Spotfire_Dxp_Data_Formatters.md)