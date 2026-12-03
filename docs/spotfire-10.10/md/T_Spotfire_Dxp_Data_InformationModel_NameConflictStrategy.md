# NameConflictStrategy Enumeration

| NameConflictStrategy Enumeration | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Represents a strategy for resolving name conflicts when
            saving to the library.Namespace:[Spotfire.Dxp.Data.InformationModel](N_Spotfire_Dxp_Data_InformationModel.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.InformationModel Namespace](N_Spotfire_Dxp_Data_InformationModel.md)