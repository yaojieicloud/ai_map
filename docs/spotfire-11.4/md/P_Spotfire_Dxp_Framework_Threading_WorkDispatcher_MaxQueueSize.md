# WorkDispatcherMaxQueueSize Property

| WorkDispatcherMaxQueueSize Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the maximum allowed number of items waiting to be dispatched.

            Before new items are added, items at the back of the queue will be canceled to make room.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public int MaxQueueSize { get; set; }
```

##### Property Value
Type:Int32The maximum queue size.
## Remarks

---
You must set this to an appropriate positive value for your application.

            If the value is0(the default), all attempts to add items will throw an exception.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[WorkDispatcher Class](T_Spotfire_Dxp_Framework_Threading_WorkDispatcher.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)