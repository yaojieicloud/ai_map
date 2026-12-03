# DataFormatterBaseFormatInvalid Method

| DataFormatterBaseFormatInvalid Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Formats an invalid value. Iferroris not null, 

            the return value includes the "(error)" string, otherwise[EmptyString](P_Spotfire_Dxp_Data_Formatters_DataFormatterBase_EmptyString.md)is returned.Namespace:[Spotfire.Dxp.Data.Formatters](N_Spotfire_Dxp_Data_Formatters.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataFormatterBase Class](T_Spotfire_Dxp_Data_Formatters_DataFormatterBase.md)[Spotfire.Dxp.Data.Formatters Namespace](N_Spotfire_Dxp_Data_Formatters.md)