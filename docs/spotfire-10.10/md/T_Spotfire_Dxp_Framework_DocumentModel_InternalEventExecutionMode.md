# InternalEventExecutionMode Enumeration

| InternalEventExecutionMode Enumeration | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Controls how an internal event handler should be executed in the different views of the document.
            A document has multiple views if the user has opened multiple browser tabs for the document in the web client, or if a javascript mashup uses
            multiple views.
Each view of the document can have different values for active page, active visualization, active data table, active marking, and active filtering selection. The value of these properties depends on the currently active view of the document. We will refer to these properties as view properties.
Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public enum InternalEventExecutionMode
```

## Members

---

|   | Member name | Value | Description |
| --- | --- | --- | --- |
|   | ExecuteWithoutView | 0 | An event handler that is declared to execute in this mode may not get or set any view property. The event handler is only executed once each time it is triggered, even if there are multiple views of the document.This mode should be used if the event handler does not get or set view properties, because it leads to best performance. |
|   | ExecuteInAffectedViews | 1 | An event handler that is declared to execute in this mode may get or set view properties. The event handler is executed for each document view where the event was triggered. Thus, if there are multiple views of the document, then the event handler may be executed multiple times.Note that, if an ordinary property was modified then the event will be executed in all views where the trigger fires. This may have performance implications so this mode should only be used if the event handler needs to get or set view properties. |
|   | ExecuteInCurrentView | 2 | An event handler that is declared to execute in this mode may get or set view properties. The event handler is executed in the document view where the event was triggered.Note that, if an ordinary property was modified then that affects all views but the event will still only execute in the view that was active when the modification took place. This ensures that the event is executed only once which is good for performance. However, the event handler may not be able enforce the invariant it is intended to enforce, in all views.This mode is rarely useful. It is provided primarily for backwards compatibility purposes and is the default for the previously existing API, because it is a trade off between the two other modes. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)