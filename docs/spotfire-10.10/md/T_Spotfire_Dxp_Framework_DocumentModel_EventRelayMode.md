# EventRelayMode Enumeration

| EventRelayMode Enumeration | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Controls how the event relay propagates events in the different views of the document.
            A document has multiple views if the user has opened multiple browser tabs for the document in the web client, or if a javascript mashup uses
            multiple views.
Each view of the document can have different values for active page, active visualization, active data table, active marking, and active filtering selection. The value of these properties depends on the currently active view of the document. This type is used to control how events from these properties are propagated. See DocumentView for further documentation.
Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public enum EventRelayMode
```

## Members

---

|   | Member name | Value | Description |
| --- | --- | --- | --- |
|   | DoNotPropagateViewEvents | 0 | The event relay does not propagate events for properties which may have different values in different views. Instead, an exception will be thrown if the event relay depends on such a property. |
|   | PropagateEventsInAffectedViews | 1 | The event relay propagates events in the views that are affected by the property change. Thus if the event relay depends on the active page then the event relay is only propagated in the view where the active page changes. If the event relay depends on a property that has the same value in all views, then the event relay will propagate the event in all views. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)