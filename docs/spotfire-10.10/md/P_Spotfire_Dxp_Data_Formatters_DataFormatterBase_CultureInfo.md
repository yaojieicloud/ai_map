# DataFormatterBaseCultureInfo Property

| DataFormatterBaseCultureInfo Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets aCultureInfoobject that defines the

            default formatting.Namespace:[Spotfire.Dxp.Data.Formatters](N_Spotfire_Dxp_Data_Formatters.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public virtual CultureInfo CultureInfo { get; set; }
```

##### Property Value
Type:CultureInfo
## Remarks

---
If a specificCultureInfois set, this will always be used, regardless of locale.

            Assigning this property to null (which is the default) means that the formatter will always be localized.
The returned CultureInfo is read-only.

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataFormatterBase Class](T_Spotfire_Dxp_Data_Formatters_DataFormatterBase.md)[Spotfire.Dxp.Data.Formatters Namespace](N_Spotfire_Dxp_Data_Formatters.md)