# BookmarkApply Method

| BookmarkApply Method | Spotfire 15.1 API Reference |
| --- | --- |
Applies this bookmark on the current analysis document.

            If the bookmark[is broken](P_Spotfire_Dxp_Application_Bookmark_IsBroken.md)then the components which are not broken will be applied.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void Apply()
```

## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | the bookmark is executed when in an invalid state, that is, it has been removed from the document. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Bookmark Class](T_Spotfire_Dxp_Application_Bookmark.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)