# DataFormatterBaseCheckReadOnly Method

| DataFormatterBaseCheckReadOnly Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
ThrowsInvalidOperationExceptionif the formatter is 

            read-only. Do this check before setting a property.Namespace:[Spotfire.Dxp.Data.Formatters](N_Spotfire_Dxp_Data_Formatters.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
protected void CheckReadOnly()
```

## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | If the formatter is read-only. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataFormatterBase Class](T_Spotfire_Dxp_Data_Formatters_DataFormatterBase.md)[Spotfire.Dxp.Data.Formatters Namespace](N_Spotfire_Dxp_Data_Formatters.md)