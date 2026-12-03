# DataFunctionDefinitionBuilderAllowCaching Property

| DataFunctionDefinitionBuilderAllowCaching Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets a value indicating whether caching of the result of the function is allowed or not.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public bool AllowCaching { get; set; }
```

##### Property Value
Type:Boolean
## Remarks

---
This is needed when the function is dependent on state outside of the Spotfire document.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataFunctionDefinitionBuilder Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinitionBuilder.md)[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)