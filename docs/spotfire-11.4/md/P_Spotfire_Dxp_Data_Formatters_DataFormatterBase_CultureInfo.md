# DataFormatterBaseCultureInfo Property

| DataFormatterBaseCultureInfo Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets aCultureInfoobject that defines the

            default formatting.Namespace:[Spotfire.Dxp.Data.Formatters](N_Spotfire_Dxp_Data_Formatters.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataFormatterBase Class](T_Spotfire_Dxp_Data_Formatters_DataFormatterBase.md)[Spotfire.Dxp.Data.Formatters Namespace](N_Spotfire_Dxp_Data_Formatters.md)