# DataFormatterBaseFormatInvalid Method

| DataFormatterBaseFormatInvalid Method | Spotfire 15.1 API Reference |
| --- | --- |
Formats an invalid value. Iferroris not null, 

            the return value includes the "(error)" string, otherwise[EmptyString](P_Spotfire_Dxp_Data_Formatters_DataFormatterBase_EmptyString.md)is returned.Namespace:[Spotfire.Dxp.Data.Formatters](N_Spotfire_Dxp_Data_Formatters.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public virtual string FormatInvalid( string error )
```

##### Parameters
errorType:SystemStringAn error string. Optional (may be null).
##### Return Value
Type:StringA string value.
##### Implements
[IDataFormatterFormatInvalid(String)](M_Spotfire_Dxp_Data_Formatters_IDataFormatter_FormatInvalid.md)
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataFormatterBase Class](T_Spotfire_Dxp_Data_Formatters_DataFormatterBase.md)[Spotfire.Dxp.Data.Formatters Namespace](N_Spotfire_Dxp_Data_Formatters.md)