# BooleanFormatterParse Method

| BooleanFormatterParse Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Convert the string to a boolean repesentation.Namespace:[Spotfire.Dxp.Data.Formatters](N_Spotfire_Dxp_Data_Formatters.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public override Object Parse( string str )
```

##### Parameters
strType:SystemStringA string value.
##### Return Value
Type:ObjectA boolean value.
##### Implements
[IDataFormatterParse(String)](M_Spotfire_Dxp_Data_Formatters_IDataFormatter_Parse.md)
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Ifstris the null reference. |
| FormatException | Ifstrcannot be prsed as a boolean value. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[BooleanFormatter Class](T_Spotfire_Dxp_Data_Formatters_BooleanFormatter.md)[Spotfire.Dxp.Data.Formatters Namespace](N_Spotfire_Dxp_Data_Formatters.md)