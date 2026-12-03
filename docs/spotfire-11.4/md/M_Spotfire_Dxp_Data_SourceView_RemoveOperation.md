# SourceViewRemoveOperation Method

| SourceViewRemoveOperation Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Removes the specified[DataOperation](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md). As a side effect, other 

            operations may be removed as well, e.g., an add rows operation

            will implicitly be removed when removing either of its source inputs.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public SourceView RemoveOperation( DataOperation operation )
```

##### Parameters
operationType:[Spotfire.Dxp.Data.DataOperationsDataOperation](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md)The operation to remove.
##### Return Value
Type:[SourceView](T_Spotfire_Dxp_Data_SourceView.md)The resulting source view.
## Remarks

---
The original source view object is not updated. Instead, a new source view object

            is returned from this method. Any further operations on the source view

            should be performed on this new instance.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10
## See Also

---

##### Reference
[SourceView Class](T_Spotfire_Dxp_Data_SourceView.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)