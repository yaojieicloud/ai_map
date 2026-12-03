# DataFormatterBaseCultureName Property

| DataFormatterBaseCultureName Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the name of the culture that defines the default formatting.Namespace:[Spotfire.Dxp.Data.Formatters](N_Spotfire_Dxp_Data_Formatters.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public string CultureName { get; set; }
```

##### Property Value
Type:String
## Remarks

---
If a specific culture is set, this will always be used, regardless of locale.

            Assigning this property to null (which is the default) means that the formatter will always be localized.

            Assigning this property to string.Empty means invariant formatting.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataFormatterBase Class](T_Spotfire_Dxp_Data_Formatters_DataFormatterBase.md)[Spotfire.Dxp.Data.Formatters Namespace](N_Spotfire_Dxp_Data_Formatters.md)