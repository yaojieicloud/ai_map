# DataLoadingBehavior Enumeration

| DataLoadingBehavior Enumeration | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
The data loading behavior of a[DataOperation](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md)in a[SourceView](T_Spotfire_Dxp_Data_SourceView.md).Namespace:[Spotfire.Dxp.Data.DataOperations](N_Spotfire_Dxp_Data_DataOperations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(31, 0)] public enum DataLoadingBehavior
```

## Members

---

|   | Member name | Value | Description |
| --- | --- | --- | --- |
|   | AlwaysNewData | 0 | New data will always be loaded when the operation is refreshed (e.g. when the analysis is opened). |
|   | NewDataWhenPossible | 1 | Data is stored in the analysis, but new data will be loaded if available when the analysis is opened. |
|   | StoredData | 2 | Data is stored in the analysis. |
|   | NotApplicable | 3 | The data loading behavior is not applicable for the operation. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.DataOperations Namespace](N_Spotfire_Dxp_Data_DataOperations.md)