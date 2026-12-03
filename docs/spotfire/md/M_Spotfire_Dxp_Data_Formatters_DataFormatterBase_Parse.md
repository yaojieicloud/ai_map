# DataFormatterBaseParse Method

| DataFormatterBaseParse Method | Spotfire 15.1 API Reference |
| --- | --- |
Override this method to convert a string value to an object.Namespace:[Spotfire.Dxp.Data.Formatters](N_Spotfire_Dxp_Data_Formatters.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataFormatterBase Class](T_Spotfire_Dxp_Data_Formatters_DataFormatterBase.md)[Spotfire.Dxp.Data.Formatters Namespace](N_Spotfire_Dxp_Data_Formatters.md)