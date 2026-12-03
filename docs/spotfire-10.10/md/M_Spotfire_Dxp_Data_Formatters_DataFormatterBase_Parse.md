# DataFormatterBaseParse Method

| DataFormatterBaseParse Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Override this method to convert a string value to an object.Namespace:[Spotfire.Dxp.Data.Formatters](N_Spotfire_Dxp_Data_Formatters.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public abstract Object Parse( string str )
```

##### Parameters
strType:SystemStringA string value to convert.
##### Return Value
Type:ObjectAn object.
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataFormatterBase Class](T_Spotfire_Dxp_Data_Formatters_DataFormatterBase.md)[Spotfire.Dxp.Data.Formatters Namespace](N_Spotfire_Dxp_Data_Formatters.md)