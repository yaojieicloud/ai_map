# IDataFormatterParse Method

| IDataFormatterParse Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Converts a string representation to an object.Namespace:[Spotfire.Dxp.Data.Formatters](N_Spotfire_Dxp_Data_Formatters.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
Object Parse( string str )
```

##### Parameters
strType:SystemStringThe string to convert.
##### Return Value
Type:ObjectAn object.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| FormatException | Ifstris in an invalid format. |
| ArgumentNullException | Ifstris the null reference. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[IDataFormatter Interface](T_Spotfire_Dxp_Data_Formatters_IDataFormatter.md)[Spotfire.Dxp.Data.Formatters Namespace](N_Spotfire_Dxp_Data_Formatters.md)