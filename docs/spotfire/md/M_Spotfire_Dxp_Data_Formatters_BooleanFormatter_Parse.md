# BooleanFormatterParse Method

| BooleanFormatterParse Method | Spotfire 15.1 API Reference |
| --- | --- |
Convert the string to a boolean repesentation.Namespace:[Spotfire.Dxp.Data.Formatters](N_Spotfire_Dxp_Data_Formatters.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[BooleanFormatter Class](T_Spotfire_Dxp_Data_Formatters_BooleanFormatter.md)[Spotfire.Dxp.Data.Formatters Namespace](N_Spotfire_Dxp_Data_Formatters.md)