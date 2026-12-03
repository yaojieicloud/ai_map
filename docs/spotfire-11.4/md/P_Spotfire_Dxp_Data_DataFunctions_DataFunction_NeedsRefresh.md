# DataFunctionNeedsRefresh Property

| DataFunctionNeedsRefresh Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets a value indicating whether the data function needs to be refreshed.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public bool NeedsRefresh { get; }
```

##### Property Value
Type:Boolean
## Remarks

---
This occurs when the input to the function have changed since it was previously executed.
This value may be expensive to calculated.

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataFunction Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunction.md)[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)