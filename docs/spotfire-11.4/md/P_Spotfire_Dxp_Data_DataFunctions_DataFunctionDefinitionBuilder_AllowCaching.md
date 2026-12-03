# DataFunctionDefinitionBuilderAllowCaching Property

| DataFunctionDefinitionBuilderAllowCaching Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets a value indicating whether caching of the result of the function is allowed or not.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataFunctionDefinitionBuilder Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionDefinitionBuilder.md)[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)