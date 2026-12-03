# DataFormatterBaseFormatInvalid Method

| DataFormatterBaseFormatInvalid Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Formats an invalid value. Iferroris not null, 

            the return value includes the "(error)" string, otherwise[EmptyString](P_Spotfire_Dxp_Data_Formatters_DataFormatterBase_EmptyString.md)is returned.Namespace:[Spotfire.Dxp.Data.Formatters](N_Spotfire_Dxp_Data_Formatters.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataFormatterBase Class](T_Spotfire_Dxp_Data_Formatters_DataFormatterBase.md)[Spotfire.Dxp.Data.Formatters Namespace](N_Spotfire_Dxp_Data_Formatters.md)