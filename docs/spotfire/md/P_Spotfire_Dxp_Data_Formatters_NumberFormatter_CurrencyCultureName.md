# NumberFormatterCurrencyCultureName Property

| NumberFormatterCurrencyCultureName Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the name of the culture that defines the currency formatting.Namespace:[Spotfire.Dxp.Data.Formatters](N_Spotfire_Dxp_Data_Formatters.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public string CurrencyCultureName { get; set; }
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
[NumberFormatter Class](T_Spotfire_Dxp_Data_Formatters_NumberFormatter.md)[Spotfire.Dxp.Data.Formatters Namespace](N_Spotfire_Dxp_Data_Formatters.md)