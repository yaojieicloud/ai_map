# StringFormatterParse Method

| StringFormatterParse Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Returns the string value; no actual conversion is performed.Namespace:[Spotfire.Dxp.Data.Formatters](N_Spotfire_Dxp_Data_Formatters.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public override Object Parse( string str )
```

##### Parameters
strType:SystemStringA string value.
##### Return Value
Type:ObjectA formatted string value.
##### Implements
[IDataFormatterParse(String)](M_Spotfire_Dxp_Data_Formatters_IDataFormatter_Parse.md)
## Exceptions

---

| Exception | Condition |
| --- | --- |
| FormatException | Ifstris in an invalid format. |
| ArgumentNullException | Ifstris null. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[StringFormatter Class](T_Spotfire_Dxp_Data_Formatters_StringFormatter.md)[Spotfire.Dxp.Data.Formatters Namespace](N_Spotfire_Dxp_Data_Formatters.md)