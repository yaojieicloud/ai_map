# DocumentViewBeginUse Method

| DocumentViewBeginUse Method | Spotfire 15.1 API Reference |
| --- | --- |
Sets the specifed document view as the current view of the document for the current thread.
The current view of the document determines the value of the properties for active page, active visualization, active data table, active marking, and active filtering selection.
This method returns a handle that must be disposed. The current document view will be restored when the handle is disposed.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static IDisposable BeginUse( DocumentView documentView )
```

##### Parameters
documentViewType:[Spotfire.Dxp.Framework.DocumentModelDocumentView](T_Spotfire_Dxp_Framework_DocumentModel_DocumentView.md)The document view, ornull.
##### Return Value
Type:IDisposableA handle that should be disposed when the specifed view no longer should be the current view.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DocumentView Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentView.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)