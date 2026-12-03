# BookmarkApply Method

| BookmarkApply Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Applies this bookmark on the current analysis document.

            If the bookmark[is broken](P_Spotfire_Dxp_Application_Bookmark_IsBroken.md)then the components which are not broken will be applied.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Bookmark Class](T_Spotfire_Dxp_Application_Bookmark.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)