# NumberFormatNegativePattern Enumeration

| NumberFormatNegativePattern Enumeration | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Defines how negative values are formatted.Namespace:[Spotfire.Dxp.Data.Formatters](N_Spotfire_Dxp_Data_Formatters.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Formatters Namespace](N_Spotfire_Dxp_Data_Formatters.md)