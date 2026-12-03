# LibraryManagerConflictResolution Enumeration

| LibraryManagerConflictResolution Enumeration | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
When copying or moving library items to a new folder how should any conflict be resolved.Namespace:[Spotfire.Dxp.Framework.Library](N_Spotfire_Dxp_Framework_Library.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public enum ConflictResolution
```

## Members

---

|   | Member name | Value | Description |
| --- | --- | --- | --- |
|   | KeepOld | 0 | Resolve by keeping the old and not overwriting. |
|   | KeepNew | 1 | Resolve by overwriting the old item with the new item. |
|   | KeepBoth | 2 | Resolve by keeping both items. The new item will have (2) added to the end of the title. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.Library Namespace](N_Spotfire_Dxp_Framework_Library.md)