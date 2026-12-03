# NameConflictStrategy Enumeration

| NameConflictStrategy Enumeration | Spotfire 15.1 API Reference |
| --- | --- |
Represents a strategy for resolving name conflicts when
            saving to the library.Namespace:[Spotfire.Dxp.Data.InformationModel](N_Spotfire_Dxp_Data_InformationModel.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public enum NameConflictStrategy
```

## Members

---

|   | Member name | Value | Description |
| --- | --- | --- | --- |
|   | ThrowException | 0 | Resolve by throwing exception. |
|   | CreateUniqueName | 1 | Resolve by renaming the new item to a unique name. |
|   | Ignore | 2 | Resolve by not saving the new item. |
|   | Replace | 3 | Resolve by replacing the old item with the new. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data.InformationModel Namespace](N_Spotfire_Dxp_Data_InformationModel.md)