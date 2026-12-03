# DataFormatterBaseClone Method

| DataFormatterBaseClone Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Returns a writable copy of this formatter.Namespace:[Spotfire.Dxp.Data.Formatters](N_Spotfire_Dxp_Data_Formatters.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public Object Clone()
```

##### Return Value
Type:ObjectA new formatter copied from the original

            formatter
##### Implements
ICloneableClone
## Remarks

---
The clone is writable even if the original formatter is 

            read-only
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataFormatterBase Class](T_Spotfire_Dxp_Data_Formatters_DataFormatterBase.md)[Spotfire.Dxp.Data.Formatters Namespace](N_Spotfire_Dxp_Data_Formatters.md)