# DataFunctionInputSelections Property

| DataFunctionInputSelections Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets a readonly list of the selections to use when calculating the expression.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public IList<DataSelection> Selections { get; }
```

##### Property Value
Type:IList[DataSelection](T_Spotfire_Dxp_Data_DataSelection.md)
## Remarks

---
The expression is calculated on the

            intersection of all the included selections.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataFunctionInput Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionInput.md)[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)