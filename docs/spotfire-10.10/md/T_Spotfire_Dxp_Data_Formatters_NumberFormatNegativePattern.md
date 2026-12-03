# NumberFormatNegativePattern Enumeration

| NumberFormatNegativePattern Enumeration | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Defines how negative values are formatted.Namespace:[Spotfire.Dxp.Data.Formatters](N_Spotfire_Dxp_Data_Formatters.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
|   | NegativeSign | 0 | Use negative sign from[CultureInfo](P_Spotfire_Dxp_Data_Formatters_NumberFormatter_CultureInfo.md). |
|   | Parentheses | 1 | Use parenthesis with the pattern:(n), wherenis the positive number format in[CultureInfo](P_Spotfire_Dxp_Data_Formatters_NumberFormatter_CultureInfo.md). |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Formatters Namespace](N_Spotfire_Dxp_Data_Formatters.md)