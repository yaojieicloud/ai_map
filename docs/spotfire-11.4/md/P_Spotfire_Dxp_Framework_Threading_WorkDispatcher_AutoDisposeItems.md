# WorkDispatcherAutoDisposeItems Property

| WorkDispatcherAutoDisposeItems Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets a value indicating whether work items should be automatically disposed.

            The default value istrue. Manipulating this flag should be avoided whenever possible.

            Instead use work item handlers to make sure that work items are not disposed too early.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public bool AutoDisposeItems { get; set; }
```

##### Property Value
Type:Booleantrueif work items should be automatically disposed; otherwise,false.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[WorkDispatcher Class](T_Spotfire_Dxp_Framework_Threading_WorkDispatcher.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)[Spotfire.Dxp.Framework.ThreadingWorkItemHandlerTItem](T_Spotfire_Dxp_Framework_Threading_WorkItemHandler_1.md)