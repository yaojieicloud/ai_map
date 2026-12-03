# NumberFormatterFormatString Property

| NumberFormatterFormatString Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets a format string that defines how values are formatted.Namespace:[Spotfire.Dxp.Data.Formatters](N_Spotfire_Dxp_Data_Formatters.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public string FormatString { get; set; }
```

##### Property Value
Type:String
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | The property is being set and the formatter is read-only. |

## Remarks

---
TheFormatStringis automatically updated whenever

            a property is changed. Setting theFormatStringexplicitly 

            will change the[Category](P_Spotfire_Dxp_Data_Formatters_NumberFormatter_Category.md)toCustom.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[NumberFormatter Class](T_Spotfire_Dxp_Data_Formatters_NumberFormatter.md)[Spotfire.Dxp.Data.Formatters Namespace](N_Spotfire_Dxp_Data_Formatters.md)