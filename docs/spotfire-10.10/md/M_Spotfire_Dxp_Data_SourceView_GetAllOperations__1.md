# SourceViewGetAllOperationsT Method

| SourceViewGetAllOperationsT Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets all[DataOperation](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md)s of a certain type.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public IReadOnlyList<T> GetAllOperations<T>() where T : DataOperation
```

##### Type Parameters
TThe type of the DataOperation.
##### Return Value
Type:IReadOnlyListTA list of[DataOperation](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md)s.
## Remarks

---
This is a convenience method, which traverses the tree

            of operations and returns a flat list.

            The operation that was performed last is last in the returned list.

            If structure is important, then use[LastOperation](P_Spotfire_Dxp_Data_SourceView_LastOperation.md)to

            traverse the tree.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[SourceView Class](T_Spotfire_Dxp_Data_SourceView.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)